function problema_19_23()
  % Problema 19.23 (Alexander y Sadiku, 3.ª ed., sección 19.3): parámetros y en s y respuesta a un escalón.
  % Figura 19.84.
  y11 = [1 2]; y12 = [-1 -1]; y22 = [1 1 1]; y22_den = [1 0];   % y22 = (s^2 + s + 1)/s
  % s [(1 + y11)(y22 + 1/2) - y12 y21] = (s + 3)(s^2 + 1.5s + 1) - s (s + 1)^2
  den = conv([1 3], [1 1.5 1]) - conv([1 0], conv(y12, y12));
  den = den(find(den, 1):end);   % sin los ceros de adelante
  V2_num = 2 * (-y12);   % Vs (-y21) s = 2 (s + 1)
  printf('a) y11(s) = %s S\n', frac_tex(y11, 1));
  printf('a) y12(s) = %s S\n', frac_tex(y12, 1));
  printf('a) y21(s) = %s S\n', frac_tex(y12, 1));
  printf('a) y22(s) = %s S\n', frac_tex(y22, y22_den));
  printf('b) V2(s) = %s\n', frac_tex(V2_num, den));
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
