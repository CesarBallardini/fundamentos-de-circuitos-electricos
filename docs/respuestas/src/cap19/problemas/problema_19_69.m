function problema_19_69()
  % Problema 19.69 (Alexander y Sadiku, 3.ª ed., sección 19.7): parámetros y en s de dos redes en paralelo.
  % Figura 19.116.
  k = [1 0]; kd = [2 4];   % k = s/(2s + 4)
  y11 = k + 0.5 * kd;   % k + 0.5, sobre 2s + 4
  y12 = -2 * k - 0.5 * kd;   % -2k - 0.5, sobre 2s + 4
  y22 = conv(4 * k + 0.5 * kd, [1 0]) + [0 kd];   % (4k + 0.5 + 1/s), sobre s (2s + 4)
  printf('y11(s) = %s S\n', frac_tex(y11, kd));
  printf('y12(s) = %s S\n', frac_tex(y12, kd));
  printf('y21(s) = %s S\n', frac_tex(y12, kd));
  printf('y22(s) = %s S\n', frac_tex(y22, conv(kd, [1 0])));
end

function texto = poli_tex(c)
  % Texto KaTeX de un polinomio de coeficientes en potencias decrecientes: [1 4 13] da 's^{2} + 4s + 13'.
  grado = numel(c) - 1;
  mayor = max(abs(c));
  texto = '';
  for k = 1:numel(c)
    x = c(k);
    if abs(x) <= 1e-10 * mayor
      continue
    end
    p = grado - k + 1;
    if p == 0
      potencia = '';
    elseif p == 1
      potencia = 's';
    else
      potencia = sprintf('s^{%d}', p);
    end
    modulo = sprintf('%.4g', abs(x));
    if strcmp(modulo, '1') && ~isempty(potencia)
      cuerpo = potencia;
    else
      cuerpo = [modulo potencia];
    end
    if isempty(texto)
      if x < 0
        texto = ['-' cuerpo];
      else
        texto = cuerpo;
      end
    elseif x < 0
      texto = [texto ' - ' cuerpo];
    else
      texto = [texto ' + ' cuerpo];
    end
  end
  if isempty(texto)
    texto = '0';
  end
end

function texto = frac_tex(num, den)
  % Texto KaTeX de num/den, con el denominador mónico (los dos divididos por su primer coeficiente).
  num = num / den(1);
  den = den / den(1);
  if numel(den) == 1
    texto = ['$' poli_tex(num) '$'];
  else
    texto = ['$\frac{' poli_tex(num) '}{' poli_tex(den) '}$'];
  end
end
