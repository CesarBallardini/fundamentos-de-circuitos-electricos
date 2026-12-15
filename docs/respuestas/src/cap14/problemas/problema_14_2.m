function problema_14_2()
  % Problema 14.2 (Alexander y Sadiku, 3.ª ed., sección 14.2): divisor RC con la salida en una resistencia.
  % H = R2/(R1 + R2 + 1/sC) = 2s/(12s + 8), con R1 = 10 Ω, R2 = 2 Ω y C = 1/8 F.
  R1 = 10;
  R2 = 2;
  C = 1 / 8;
  num = [R2 * C, 0];   % H = R2 sC/((R1 + R2) sC + 1)
  den = [(R1 + R2) * C, 1];

  H_inf = 0;
  if numel(num) == numel(den)
    H_inf = num(1) / den(1);
  end
  printf('H(s) = %s\n', fraccion(num, den));
  printf('H(0) = %.6g\n', num(end) / den(end));
  printf('H(∞) = %.6g\n', H_inf);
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
