function problema_19_5()
  % Problema 19.5 (Alexander y Sadiku, 3.ª ed., sección 19.2): parámetros z en s de una π.
  % Figura 19.69.
  n11 = conv([1 1], [1 1]) + [0 0 1];   % (1 + s)^2 + 1: y11 (s + 1)
  n22 = conv([1 0], [1 1]) + [0 0 1];   % s (1 + s) + 1: y22 (s + 1)
  delta = conv(n11, n22) - [0 0 0 0 1];   % Dy (s + 1)^2
  D = deconv(delta, [1 1]);   % se cancela un factor (s + 1)
  printf('z11(s) = %s Ω\n', frac_tex(n22, D));
  printf('z12(s) = %s Ω\n', frac_tex(1, D));
  printf('z21(s) = %s Ω\n', frac_tex(1, D));
  printf('z22(s) = %s Ω\n', frac_tex(n11, D));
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
