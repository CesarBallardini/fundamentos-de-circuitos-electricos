function problema_19_49()
  % Problema 19.49 (Alexander y Sadiku, 3.ª ed., sección 19.5): parámetros de transmisión en s de una π.
  % Figura 19.103.
  Y = [1 1];   % s + 1
  s = [1 0];   % denominador común
  ZYs = Y;     % Z Y s = (s + 1)
  A = s + ZYs;   % (1 + ZY) s
  C = conv(Y, 2 * s + ZYs);   % Y (2 + ZY) s
  printf('A(s) = %s\n', frac_tex(A, s));
  printf('B(s) = %s Ω\n', frac_tex(1, s));
  printf('C(s) = %s S\n', frac_tex(C, s));
  printf('D(s) = %s\n', frac_tex(A, s));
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
