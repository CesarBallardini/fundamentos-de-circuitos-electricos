function problema_14_90()
  % Problema 14.90 (Alexander y Sadiku, 3.ª ed., sección 14.10): pasaaltas RL con dos resistores.
  % H = sLR2/(sL(R1 + R2) + R1R2), con R1 = R2 = 100 Ω y L = 2 mH; ωc = R1R2/((R1 + R2)L).
  R1 = 100;
  R2 = 100;
  L = 2e-3;
  num = [L * R2, 0];
  den = [L * (R1 + R2), R1 * R2];
  s = 2i * pi * [1 1e3 1e5];
  printf('H(s) = %s\n', fraccion(num, den));
  printf('H(0) = %.6g\n', num(end) / den(end));
  printf('H(∞) = %.6g\n', num(1) / den(1));
  printf('fc = %.6g Hz\n', R1 * R2 / ((R1 + R2) * L) / (2 * pi));
  printf('|H| en 1 Hz, 1 kHz y 100 kHz = %s\n', lista(abs(polyval(num, s) ./ polyval(den, s))));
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

function texto = lista(x)
  % Los valores separados por comas, con 6 cifras.
  texto = strjoin(arrayfun(@(v) sprintf('%.6g', v), x, 'UniformOutput', false), ', ');
end
