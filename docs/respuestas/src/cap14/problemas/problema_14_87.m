function problema_14_87()
  % Problema 14.87 (Alexander y Sadiku, 3.ª ed., sección 14.10): escalera CR de tres secciones.
  % Escalera recorrida desde la salida (V ← sV + I en cada capacitor): H = s³/(s³ + 6s² + 5s + 1).
  v = 1;   % en la salida: Vo = 1 y la corriente del último resistor
  i = 1;
  for seccion = 1:3
    v = restar(conv(v, [1 0]), -i);   % el capacitor, multiplicando por s
    i = conv(i, [1 0]);
    if seccion < 3
      i = restar(i, -v);   % más la corriente del resistor de 1 Ω
    end
  end
  num = [1 0 0 0];
  den = v;
  omega0 = cruces(num, den, 1 / sqrt(2));
  printf('H(s) = %s\n', fraccion(num, den));
  printf('H(0) = %.6g\n', num(end) / den(end));
  printf('H(∞) = %.6g\n', num(1) / den(1));
  printf('tipo = %s\n', 'pasaaltas');
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('f0 = %.6g Hz\n', omega0 / (2 * pi));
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

function w = cruces(num, den, nivel)
  % Pulsaciones donde |H| = nivel: raíces positivas de |N|² − nivel²·|D|² en x = ω².
  e = abs(den(end) / den(1))^(1 / (numel(den) - 1));
  n2 = modulo2(escalado(num, e));
  d2 = modulo2(escalado(den, e));
  w = e * sqrt(positivas(roots(restar(n2, nivel^2 * d2))));
end
