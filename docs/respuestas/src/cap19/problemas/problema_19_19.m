function problema_19_19()
  % Problema 19.19 (Alexander y Sadiku, 3.ª ed., sección 19.3): parámetros y en s con un capacitor y una bobina.
  % Figura 19.80.
  C = 1; L = 1; R = 1 + 1;   % R: los dos resistores en serie
  printf('y11(s) = %s S\n', frac_tex([C, 1 / R], 1));
  printf('y12(s) = %s S\n', frac_tex(-1 / R, 1));
  printf('y21(s) = %s S\n', frac_tex(-1 / R, 1));
  printf('y22(s) = %s S\n', frac_tex([1 / R, 1 / L], [1 0]));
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
