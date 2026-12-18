function problema_8_2()
  % Problema 8.2 (Alexander y Sadiku, 3.ª ed., sección 8.2): tres corrientes con una llave que conecta 60 kΩ.
  % Estados vC e iL; el nodo b se elimina con la LCK: vb = vb0 + kb*vC. Antes, vC = 0 e iL = 80/45k.
  C = 1e-6;  L = 2e-3;
  g = 1 / 25e3 + 1 / 60e3 + 1 / 20e3;   % conductancias del nodo b
  kb = 1 / 20e3 / g;                    % vb = vb0 + kb*vC
  vb0 = 80 / 25e3 / g;
  matriz = [(kb - 1) / 20e3 / C, -1 / C; 1 / L, 0];
  entrada = [vb0 / 20e3 / C; 0];
  x0 = [0; 80 / 45e3];
  iR = estado(matriz, entrada, x0, [-kb / 25e3, 0], (80 - vb0) / 25e3);
  iL = estado(matriz, entrada, x0, [0, 1], 0);
  iC = estado(matriz, entrada, x0, [(kb - 1) / 20e3, -1], vb0 / 20e3);
  imprimir([amortiguamiento(iL); transitorio('iR', 'mA', iR, 1e3, true); ...
            transitorio('iL', 'mA', iL, 1e3, true); transitorio('iC', 'mA', iC, 1e3, true)]);
end

function imprimir(r)
  % Imprime cada magnitud de la lista {clave, valor}: «nombre = valor unidad».
  for k = 1:size(r, 1)
    clave = r{k, 1};
    valor = r{k, 2};
    nombre = clave;
    unidad = '';
    j = strfind(clave, ' [');
    if ~isempty(j) && clave(end) == ']'
      nombre = clave(1:j(1) - 1);
      unidad = clave(j(1) + 2:end - 1);
    end
    if ischar(valor)
      texto = valor;
    else
      texto = strjoin(arrayfun(@(x) sprintf('%.6g', x), valor, 'UniformOutput', false), ', ');
    end
    printf('%s\n', deblank([nombre ' = ' texto ' ' unidad]));
  end
end

function f = segundo_orden(a1, a0, inicial, derivada, final)
  % Respuesta x(t) = final + natural, con la natural de s^2 + a1*s + a0 = 0, para t > 0. Las constantes
  % resultan de x(0+) = inicial y dx/dt(0+) = derivada. Tres formas, según alfa = a1/2 y omega0 = sqrt(a0):
  % A*e^(s1*t) + B*e^(s2*t), (A + B*t)*e^(-alfa*t) y e^(-alfa*t)*(A*cos(wd*t) + B*sin(wd*t)).
  f.a1 = a1;
  f.a0 = a0;
  f.inicial = inicial;
  f.derivada0 = derivada;
  f.final = final;
  f.alfa = a1 / 2;
  f.omega0 = NaN;
  if a0 >= 0
    f.omega0 = sqrt(a0);
  end
  f.omega_d = 0;
  discriminante = f.alfa^2 - a0;
  salto = inicial - final;
  if abs(discriminante) <= 1e-9 * max(f.alfa^2, abs(a0))
    f.forma = 'critica';
    f.raices = [-f.alfa, -f.alfa];
    f.coef = [salto, derivada + f.alfa * salto];
  elseif discriminante > 0
    f.forma = 'real';
    raiz = sqrt(discriminante);
    s1 = -f.alfa + raiz;
    s2 = -f.alfa - raiz;
    f.raices = [s1, s2];
    b = (derivada - s1 * salto) / (s2 - s1);
    f.coef = [salto - b, b];
  else
    f.forma = 'compleja';
    f.omega_d = sqrt(-discriminante);
    f.raices = [complex(-f.alfa, f.omega_d), complex(-f.alfa, -f.omega_d)];
    f.coef = [salto, (derivada + f.alfa * salto) / f.omega_d];
  end
end

function texto = caso(f)
  % El tipo de respuesta, según alfa y omega0.
  if f.a0 < 0
    texto = 'inestable (raíces reales de signo opuesto)';
  elseif f.a0 == 0
    texto = 'una raíz nula y otra real negativa';
  elseif strcmp(f.forma, 'critica')
    texto = 'críticamente amortiguado';
  elseif strcmp(f.forma, 'real')
    texto = 'sobreamortiguado';
  elseif f.alfa == 0
    texto = 'no amortiguado';
  else
    texto = 'subamortiguado';
  end
end

function r = amortiguamiento(f)
  % alfa, omega0 (y omega_d si es subamortiguado) y el tipo de respuesta; con a0 < 0, las raíces.
  if f.a0 < 0
    r = {'raíces [1/s]', f.raices; 'caso', caso(f)};
    return
  end
  r = {'α [Np/s]', f.alfa; 'ω0 [rad/s]', f.omega0};
  if strcmp(f.forma, 'compleja') && f.alfa ~= 0
    r(end + 1, :) = {'ωd [rad/s]', f.omega_d};
  end
  r(end + 1, :) = {'caso', caso(f)};
end

function r = transitorio(nombre, unidad, f, escala, con_derivada)
  % Valor inicial, derivada inicial, valor final y la expresión de una respuesta, con la unidad en la clave.
  r = {[nombre '(0+) [' unidad ']'], f.inicial * escala};
  if con_derivada
    r(end + 1, :) = {['d' nombre '/dt(0+) [' unidad '/s]'], f.derivada0 * escala};
  end
  r(end + 1, :) = {[nombre '(∞) [' unidad ']'], f.final * escala};
  r(end + 1, :) = {[nombre '(t) [' unidad ']'], formula(f, escala)};
end

function texto = formula(f, escala)
  % La expresión KaTeX de una respuesta, entre signos de dólar.
  texto = ['$' latex(f, escala) '$'];
end

function texto = latex(f, escala)
  % La expresión en KaTeX, sin los signos de dólar; escala cambia la unidad (1e3 para mA).
  a = f.coef(1) * escala;
  b = f.coef(2) * escala;
  constante = f.final * escala;
  natural = cell(0, 2);
  if strcmp(f.forma, 'real')
    c = [a, b];
    for k = 1:2
      s = f.raices(k);
      if abs(s) < 1e-12 * max(1, abs(f.alfa))
        constante = constante + c(k);
      else
        natural(end + 1, :) = {c(k), ['e^{' producto(s) '}']};
      end
    end
  elseif strcmp(f.forma, 'critica')
    exponencial = ['e^{' producto(-f.alfa) '}'];
    if abs(b) <= 1e-9 * abs(a)
      natural(end + 1, :) = {a, exponencial};
    elseif abs(a) <= 1e-9 * abs(b)
      natural(end + 1, :) = {b, ['t' exponencial]};
    else
      signo = 1;
      if a < 0 && b < 0
        signo = -1;
      end
      natural(end + 1, :) = {signo, ['(' suma({signo * a, ''; signo * b, 't'}, 1e-9) ')' exponencial]};
    end
  else
    exponencial = '';
    if f.alfa ~= 0
      exponencial = ['e^{' producto(-f.alfa) '}'];
    end
    argumento = producto(f.omega_d);
    coseno = ['\cos(' argumento ')'];
    seno = ['\sin(' argumento ')'];
    if isempty(exponencial)
      natural(end + 1, :) = {a, coseno};
      natural(end + 1, :) = {b, seno};
    elseif abs(b) <= 1e-9 * abs(a)
      natural(end + 1, :) = {a, [exponencial coseno]};
    elseif abs(a) <= 1e-9 * abs(b)
      natural(end + 1, :) = {b, [exponencial seno]};
    else
      signo = 1;
      if a < 0 && b < 0
        signo = -1;
      end
      natural(end + 1, :) = {signo, [exponencial '(' suma({signo * a, coseno; signo * b, seno}, 1e-9) ')']};
    end
  end
  texto = suma([{constante, ''}; natural], 1e-9);
end

function texto = suma(terminos, tolerancia)
  % Suma KaTeX de términos {coeficiente, factor}; el coeficiente 1 se omite delante de un factor.
  % Se omiten los términos menores que tolerancia*(el mayor); con tolerancia 0, sólo los nulos.
  mayor = 0;
  for k = 1:size(terminos, 1)
    mayor = max(mayor, abs(terminos{k, 1}));
  end
  texto = '';
  for k = 1:size(terminos, 1)
    c = terminos{k, 1};
    factor = terminos{k, 2};
    if abs(c) <= tolerancia * mayor || c == 0
      continue
    end
    modulo = numero(abs(c));
    if isempty(factor)
      cuerpo = modulo;
    elseif strcmp(modulo, '1')
      cuerpo = factor;
    else
      cuerpo = [modulo factor];
    end
    if isempty(texto) && c < 0
      texto = ['-' cuerpo];
    elseif isempty(texto)
      texto = cuerpo;
    elseif c < 0
      texto = [texto ' - ' cuerpo];
    else
      texto = [texto ' + ' cuerpo];
    end
  end
  if isempty(texto)
    texto = '0';
  end
end

function texto = producto(s)
  % El producto s*t en KaTeX: «-2t», «-t», «10t», «-0.2639t».
  modulo = numero(abs(s));
  texto = '';
  if s < 0
    texto = '-';
  end
  if ~strcmp(modulo, '1')
    texto = [texto modulo];
  end
  texto = [texto 't'];
end

function texto = numero(x)
  % Número con 4 cifras significativas, apto para una fórmula KaTeX (potencias de 10 como «\times 10^{n}»).
  if abs(x) < 1e-12
    texto = '0';
    return
  end
  texto = sprintf('%.4g', x);
  k = find(texto == 'e', 1);
  if ~isempty(k)
    texto = [texto(1:k - 1) '\times 10^{' sprintf('%d', str2double(texto(k + 1:end))) '}'];
  end
end

function f = estado(matriz, entrada, x0, salida, directa)
  % Respuesta y = salida*x + directa del sistema dx/dt = matriz*x + entrada (entrada constante), desde x0.
  % La ecuación característica es s^2 - traza*s + det = 0; el valor final, el punto de equilibrio.
  final = -(matriz \ entrada);
  f = segundo_orden(-trace(matriz), det(matriz), salida * x0 + directa, salida * (matriz * x0 + entrada), ...
                    salida * final + directa);
end
