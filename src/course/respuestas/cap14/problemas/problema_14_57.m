function problema_14_57()
  % Problema 14.57 (Alexander y Sadiku, 3.ª ed., sección 14.7): dos escaleras que son el mismo pasabanda.
  % Las dos escaleras dan Va = Vb(s + 1)/s y Vi = Va(2s + 1) − sVb: H = s/(s² + 3s + 1).
  num = [1 0];
  den = conv([1 1], [2 1]) - [1 0 0];
  omega0 = sqrt(den(3) / den(1));
  B = den(2) / den(1);
  printf('a) H(s) = %s\n', fraccion(num, den));
  printf('a) ω0 = %.6g rad/s\n', omega0);
  printf('a) B = %.6g rad/s\n', B);
  printf('b) H(s) = %s\n', fraccion(num, den));
  printf('b) ω0 = %.6g rad/s\n', omega0);
  printf('b) B = %.6g rad/s\n', B);
  printf('H máximo = %.6g\n', num(1) / den(2));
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
