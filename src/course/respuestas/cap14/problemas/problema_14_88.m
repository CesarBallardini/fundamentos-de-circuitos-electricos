function problema_14_88()
  % Problema 14.88 (Alexander y Sadiku, 3.ª ed., sección 14.10): pasabanda de cuarto orden.
  % H = 2s²/(4s⁴ + 8s³ + 9s² + 5s + 1) = 0.5s²/((s + 0.5)²(s² + s + 1)); máximos de |H| en x = ω².
  Z1 = [2 1];   % 1 + 2s
  num = [2 0 0];
  den = restar(conv(Z1, [1 0]), -conv(Z1, restar(conv(Z1, [1 0 1]), -[2 0 0])));
  % Forma estándar: den = 4(s + 0.5)^2 (s^2 + s + 1).
  k = num(1) / (den(1) * 0.5^2 * 1^2);
  n0 = 2;
  simples = [0.5 -2];
  cuad = [1 0.5 -1];
  picos = maximos(num, den);
  printf('H(s) = %s\n', fraccion(num, den));
  printf('H(0) = %.6g\n', num(end) / den(end));
  printf('H(∞) = %.6g\n', 0);
  printf('ω de los máximos = %s rad/s\n', lista(picos));
  printf('|H| en los máximos = %s dB\n', lista(20 * log10(abs(polyval(num, 1i * picos) ./ polyval(den, 1i * picos)))));
  printf('forma estándar = %s\n', forma_estandar(k, n0, simples, cuad, 'j\omega'));
  printf('esquinas = %s rad/s\n', lista(sort([simples(:, 1); cuad(:, 1)])));
end

function t = numero(x)
  % Número con 4 cifras significativas, en KaTeX (1.5e+08 se escribe 1.5\times 10^{8}).
  if abs(x) < 1e-12
    t = '0';
    return
  end
  t = sprintf('%.4g', x);
  k = strfind(t, 'e');
  if ~isempty(k)
    t = sprintf('%s\\times 10^{%d}', t(1:k - 1), str2double(t(k + 1:end)));
  end
end

function t = polinomio(c)
  % El polinomio en s de coeficientes c (del de mayor grado al independiente), en KaTeX.
  partes = {};
  for i = 1:numel(c)
    x = c(i);
    k = numel(c) - i;   % grado del término
    if x == 0
      continue
    end
    if k == 0
      potencia = '';
    elseif k == 1
      potencia = 's';
    else
      potencia = sprintf('s^{%d}', k);
    end
    if abs(x) == 1 && k > 0
      modulo = '';
    else
      modulo = numero(abs(x));
    end
    separador = '';
    if ~isempty(modulo) && modulo(end) == '}' && ~isempty(potencia)
      separador = ' ';
    end
    if isempty(partes)
      signo = repmat('-', 1, x < 0);
    elseif x < 0
      signo = '- ';
    else
      signo = '+ ';
    end
    partes{end + 1} = [signo modulo separador potencia];
  end
  t = '0';
  if ~isempty(partes)
    t = strjoin(partes, ' ');
  end
end

function t = fraccion(num, den)
  % num/den en KaTeX, con el denominador mónico y los coeficientes redondeados a 12 cifras.
  redondear = @(x) arrayfun(@(v) str2double(sprintf('%.12g', v)), x);
  num = redondear(num / den(1));
  den = redondear(den / den(1));
  signo = '';
  if all(num <= 0)
    signo = '-';
    num = -num;
  end
  t = ['$' signo '\frac{' polinomio(num) '}{' polinomio(den) '}$'];
end

function t = forma_estandar(k, n0, simples, cuad, var)
  % La forma estándar en KaTeX, como la página de respuestas.
  arriba = {};
  abajo = {};
  if n0 ~= 0
    texto = var;
    if abs(n0) ~= 1
      texto = ['(' var ')'];
    end
    [arriba, abajo] = poner(arriba, abajo, texto, n0);
  end
  for i = 1:size(simples, 1)
    texto = ['(1 + ' var '/' numero(simples(i, 1)) ')'];
    if simples(i, 1) == 1
      texto = ['(1 + ' var ')'];
    end
    [arriba, abajo] = poner(arriba, abajo, texto, simples(i, 2));
  end
  for i = 1:size(cuad, 1)
    lineal = numero(2 * cuad(i, 2) / cuad(i, 1));
    if strcmp(lineal, '1')
      lineal = '';
    end
    cuadrado = [var '/' numero(cuad(i, 1))];
    if strcmp(numero(cuad(i, 1)), '1')
      cuadrado = var;
    end
    texto = ['\left[1 + j' lineal '\omega + (' cuadrado ')^{2}\right]'];
    [arriba, abajo] = poner(arriba, abajo, texto, cuad(i, 3));
  end
  kt = numero(k);
  if abs(k - 1) < 1e-12 && (~isempty(arriba) || ~isempty(abajo))
    kt = '';
  end
  numerador = [kt strjoin(arriba, '')];
  if isempty(numerador)
    numerador = '1';
  end
  t = ['$' numerador '$'];
  if ~isempty(abajo)
    t = ['$\frac{' numerador '}{' strjoin(abajo, '') '}$'];
  end
end

function [arriba, abajo] = poner(arriba, abajo, texto, n)
  % Agrega un factor arriba (n > 0) o abajo (n < 0), con su exponente si |n| > 1.
  if abs(n) ~= 1
    texto = sprintf('%s^{%d}', texto, abs(n));
  end
  if n > 0
    arriba{end + 1} = texto;
  else
    abajo{end + 1} = texto;
  end
end

function p = escalado(p, w)
  % Los coeficientes de p(w·u) en potencias de u: el de s^k se multiplica por w^k.
  p = p .* w .^ (numel(p) - 1:-1:0);
end

function m = modulo2(p)
  % |p(jω)|² como polinomio en x = ω²: p(s)·p(−s), con s² = −x.
  q = fliplr(conv(p, p .* (-1) .^ (numel(p) - 1:-1:0)));
  pares = q(1:2:end);   % coeficientes de s^0, s^2, s^4…
  m = fliplr(pares .* (-1) .^ (0:numel(pares) - 1));
end

function c = restar(a, b)
  % a − b, con los polinomios alineados por el término independiente.
  n = max(numel(a), numel(b));
  c = [zeros(1, n - numel(a)), a] - [zeros(1, n - numel(b)), b];
end

function x = positivas(r)
  % Las raíces reales y positivas, ordenadas.
  x = sort(real(r(abs(imag(r)) < 1e-9 * abs(r) & real(r) > 0)))';
end

function w = maximos(num, den)
  % Pulsaciones de los máximos locales de |H|: donde la derivada de |N|²/|D|² en x = ω² pasa de + a −.
  e = abs(den(end) / den(1))^(1 / (numel(den) - 1));
  n2 = modulo2(escalado(num, e));
  d2 = modulo2(escalado(den, e));
  d = restar(conv(polyder(n2), d2), conv(n2, polyder(d2)));
  x = positivas(roots(d));
  x = x(polyval(d, x * (1 - 1e-6)) > 0 & polyval(d, x * (1 + 1e-6)) < 0);
  w = e * sqrt(x);
end

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
