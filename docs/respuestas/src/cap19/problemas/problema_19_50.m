function problema_19_50()
  % Problema 19.50 (Alexander y Sadiku, 3.ª ed., sección 19.5): parámetros de transmisión inversa en s.
  % Figura 19.104.
  a = [0.25 0 1];   % 1 + s^2/4
  b = 2 * a + [0 1 0];   % 2a + s
  c = [0.25 0];   % s/4
  d = 2 * c + [0 1];   % 2c + 1
  printf('a(s) = %s\n', frac_tex(a, 1));
  printf('b(s) = %s Ω\n', frac_tex(b, 1));
  printf('c(s) = %s S\n', frac_tex(c, 1));
  printf('d(s) = %s\n', frac_tex(d, 1));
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
