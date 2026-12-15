function problema_19_74()
  % Problema 19.74 (Alexander y Sadiku, 3.ª ed., sección 19.7): parámetros de transmisión en s de una escalera.
  % Figura 19.120.
  T = cascada({derivacion(1), serie([1 0]), derivacion([1 0]), serie([1 0]), derivacion([1 1])});
  printf('A(s) = %s\n', frac_tex(T{1, 1}, 1));
  printf('B(s) = %s Ω\n', frac_tex(T{1, 2}, 1));
  printf('C(s) = %s S\n', frac_tex(T{2, 1}, 1));
  printf('D(s) = %s\n', frac_tex(T{2, 2}, 1));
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

function T = serie(z)
  % Matriz de transmisión de una impedancia z en serie (polinomios en s).
  T = {1, z; 0, 1};
end

function T = derivacion(y)
  % Matriz de transmisión de una admitancia y en derivación (polinomios en s).
  T = {1, 0; y, 1};
end

function T = cascada(bloques)
  % Producto de matrices de transmisión de 2 x 2 cuyos elementos son polinomios.
  T = bloques{1};
  for k = 2:numel(bloques)
    b = bloques{k};
    nuevo = cell(2);
    for i = 1:2
      for j = 1:2
        nuevo{i, j} = suma(conv(T{i, 1}, b{1, j}), conv(T{i, 2}, b{2, j}));
      end
    end
    T = nuevo;
  end
end

function c = suma(a, b)
  % Suma de dos polinomios de distinto grado.
  n = max(numel(a), numel(b));
  c = [zeros(1, n - numel(a)), a] + [zeros(1, n - numel(b)), b];
end
