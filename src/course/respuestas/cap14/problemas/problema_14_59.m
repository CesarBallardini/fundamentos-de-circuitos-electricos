function problema_14_59()
  % Problema 14.59 (Alexander y Sadiku, 3.ª ed., sección 14.7): rechazabanda visto a través de un Thevenin.
  % Thevenin 0.4Vi y R = 6 ∥ 4 Ω: H = 0.4(s²LC + 1)/(s²LC + sRC + 1), ω0 = 1/√(LC), B = R/L.
  R = 6 * 4 / (6 + 4);
  L = 1e-3;
  C = 4e-6;
  omega0 = 1 / sqrt(L * C);
  B = R / L;
  num = 0.4 * [L * C, 0, 1];
  den = [L * C, R * C, 1];
  printf('ω0 = %.6g rad/s\n', omega0);
  printf('B = %.6g rad/s\n', B);
  printf('f0 = %.6g Hz\n', omega0 / (2 * pi));
  printf('B = %.6g Hz\n', B / (2 * pi));
  printf('H(s) = %s\n', fraccion(num, den));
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
