function problema_8_5()
  % Problema 8.5 (Alexander y Sadiku, 3.ª ed., sección 8.2): derivadas iniciales con todo descargado.
  % Estados vC e iL desde cero: C dvC/dt = 4 - vC/4 - iL; L diL/dt = vC - 6 iL; i = vC/4 y v = 6 iL.
  C = 0.25;  L = 1;
  matriz = [-1 / 4 / C, -1 / C; 1 / L, -6 / L];
  entrada = [4 / C; 0];
  i = estado(matriz, entrada, [0; 0], [1 / 4, 0], 0);
  v = estado(matriz, entrada, [0; 0], [0, 6], 0);
  imprimir({'i(0+) [A]', i.inicial; 'v(0+) [V]', v.inicial; 'di/dt(0+) [A/s]', i.derivada0; ...
            'dv/dt(0+) [V/s]', v.derivada0; 'i(∞) [A]', i.final; 'v(∞) [V]', v.final});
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

function f = estado(matriz, entrada, x0, salida, directa)
  % Respuesta y = salida*x + directa del sistema dx/dt = matriz*x + entrada (entrada constante), desde x0.
  % La ecuación característica es s^2 - traza*s + det = 0; el valor final, el punto de equilibrio.
  final = -(matriz \ entrada);
  f = segundo_orden(-trace(matriz), det(matriz), salida * x0 + directa, salida * (matriz * x0 + entrada), ...
                    salida * final + directa);
end
