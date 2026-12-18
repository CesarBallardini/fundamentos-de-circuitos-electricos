function problema_14_86()
  % Problema 14.86 (Alexander y Sadiku, 3.ª ed., sección 14.10): corriente de una red con una fuente controlada.
  % I = 100(0.1R + 1)/[(2 + sRC)(sL + 2R) − (0.1R + 1)(sL + R)], con R = 1 kΩ, C = 0.5 µF y L = 1 mH.
  R = 1e3;
  C = 0.5e-6;
  L = 1e-3;
  g = 0.1;
  V = 100;
  num = V * (g * R + 1);
  den = restar(conv([R * C, 2], [L, 2 * R]), (g * R + 1) * [L, R]);
  s = 2i * pi * [1 100 1e3 10e3];
  printf('I(s) = %s A\n', fraccion(num, den));
  printf('I en 1 Hz, 100 Hz, 1 kHz y 10 kHz = %s A\n', lista_compleja(polyval(num, s) ./ polyval(den, s)));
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

function c = restar(a, b)
  % a − b, con los polinomios alineados por el término independiente.
  n = max(numel(a), numel(b));
  c = [zeros(1, n - numel(a)), a] - [zeros(1, n - numel(b)), b];
end

function texto = lista_compleja(z)
  % Los complejos separados por comas, como a+bj con 6 cifras, sin las partes menores que 1e-9 del módulo.
  re = real(z);
  im = imag(z);
  re(abs(re) < 1e-9 * abs(z)) = 0;
  im(abs(im) < 1e-9 * abs(z)) = 0;
  texto = strjoin(arrayfun(@(a, b) sprintf('%.6g%+.6gj', a, b), re, im, 'UniformOutput', false), ', ');
end
