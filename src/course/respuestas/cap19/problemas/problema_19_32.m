function problema_19_32()
  % Problema 19.32 (Alexander y Sadiku, 3.ª ed., sección 19.4): parámetros h y g en s de una T.
  % Figura 19.90.
  d = [1 0 1];   % s^2 + 1, denominador común de los h
  h11 = conv([1 1], d) + [0 0 1 0];   % (1 + s)(s^2 + 1) + s
  delta = deconv(conv(h11, [1 0]) + [0 0 0 0 1], d);   % Dh (s^2 + 1) = s^2 + s + 1
  printf('h11(s) = %s Ω\n', frac_tex(h11, d));
  printf('h12(s) = %s\n', frac_tex(1, d));
  printf('h21(s) = %s\n', frac_tex(-1, d));
  printf('h22(s) = %s S\n', frac_tex([1 0], d));
  printf('g11(s) = %s S\n', frac_tex([1 0], delta));
  printf('g12(s) = %s\n', frac_tex(-1, delta));
  printf('g21(s) = %s\n', frac_tex(1, delta));
  printf('g22(s) = %s Ω\n', frac_tex(h11, delta));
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
