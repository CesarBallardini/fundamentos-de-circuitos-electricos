function problema_15_25()
  % Problema 15.25 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): valores inicial y final, y la inversa.
  % a) Teoremas del valor inicial y final; b) inversa por fracciones parciales, evaluada en 0 y en 60 s.
  num = [5 5];
  den = conv([1 2], [1 3]);   % (s + 2)(s + 3)
  [r, p, e] = fracciones(num, den);
  printf('a) f(0+) = %s\n', numeros(valor_inicial(num, den)));
  printf('a) f(∞) = %s\n', valor_final(num, den));
  printf('b) f(t) = %s\n', '$-5e^{-2t} + 10e^{-3t}$');
  printf('b) f(0+) y f(∞) de f(t) = %s\n', numeros([inversa(r, p, e, 0), inversa(r, p, e, 60)]));
  printf('b) polos = %s\n', numeros(p));
  printf('b) residuos = %s\n', numeros(r));
end

function [r, p, e, k] = fracciones(num, den)
  % Residuos r, polos p, potencia e de cada término r/(s - p)^e y parte entera k de num/den (residue),
  % ordenados por polo (parte real y después imaginaria, de menor a mayor) y potencia, como en Python.
  [r, p, k, e] = residue(num, den);
  [~, orden] = sortrows([round(real(p) * 1e9), round(imag(p) * 1e9), e]);
  r = r(orden);
  p = p(orden);
  e = e(orden);
end

function f = inversa(r, p, e, t)
  % Parte regular de la inversa en t >= 0: suma de r t^(e-1)/(e-1)! e^(pt), las fracciones término a término.
  terminos = r .* t .^ (e - 1) ./ factorial(e - 1) .* exp(p * t);
  f = real(sum(terminos));
  if abs(f) < 1e-9 * sum(abs(terminos))   % residuo de redondeo de una suma que se anula: va a cero
    f = 0;
  end
end

function v = valor_inicial(num, den)
  % lim s F(s) con s -> inf de F = N/D: 0 si D supera a N en dos grados o más; si en uno, N y D principales.
  if numel(den) - numel(num) > 1
    v = 0;
  else
    v = num(1) / den(1);
  end
end

function texto = valor_final(num, den)
  % lim s F(s) con s -> 0, si los polos de s F(s) están todos a la izquierda; si no, el motivo.
  lista = polos(den);
  p = lista(:, 1);
  m = real(lista(:, 2));
  malos = p(real(p) > 1e-9 | (abs(real(p)) <= 1e-9 & (abs(p) > 1e-9 | m > 1)));
  if ~isempty(malos)
    textos = arrayfun(@polo_texto, malos, 'UniformOutput', false);
    texto = ['no existe: polo(s) en ' strjoin(textos', ', ')];
  elseif den(end) == 0
    texto = numeros(num(end) / den(end - 1));   % un polo simple en 0 se cancela con la s
  else
    texto = numeros(0);
  end
end

function lista = polos(den)
  % Filas [polo, multiplicidad] de D(s), las de Im >= 0, ordenadas por parte real y después imaginaria.
  raices = roots(den);
  lista = zeros(0, 2);
  for k = 1:numel(raices)
    j = find(abs(raices(k) - lista(:, 1)) < 1e-6 * max(1, abs(lista(:, 1))), 1);
    if isempty(j)
      lista(end + 1, :) = [raices(k), 1];
    else   % una raíz repetida resulta separada por el redondeo
      m = lista(j, 2);
      lista(j, :) = [(lista(j, 1) * m + raices(k)) / (m + 1), m + 1];
    end
  end
  lista = lista(imag(lista(:, 1)) >= -1e-9, :);
  lista(:, 1) = round(real(lista(:, 1)) * 1e12) / 1e12 + 1i * round(imag(lista(:, 1)) * 1e12) / 1e12;
  [~, orden] = sortrows([real(lista(:, 1)), imag(lista(:, 1))]);
  lista = lista(orden, :);
end

function texto = polo_texto(p)
  % «−2», «0.1607 ± j1.167»: 4 cifras, con el signo menos tipográfico.
  if imag(p) == 0
    texto = sprintf('%.4g', real(p));
  else
    texto = sprintf('%.4g ± j%.4g', real(p), imag(p));
  end
  texto = strrep(texto, '-', '−');
end

function texto = polos_texto(den)
  % Los polos de D(s) en texto, con su multiplicidad.
  lista = polos(den);
  nombres = {'', ' (doble)', ' (triple)'};
  textos = cell(1, size(lista, 1));
  for k = 1:size(lista, 1)
    textos{k} = [polo_texto(lista(k, 1)) nombres{real(lista(k, 2))}];
  end
  texto = strjoin(textos, ', ');
end

function texto = numeros(valores)
  % Texto de uno o varios números: 6 cifras, complejos como a+bj y las partes de redondeo en cero.
  cero = 1e-9 * max(abs(valores(:)));   % menor que esto, relativo al mayor, es redondeo
  partes = cell(1, numel(valores));
  for k = 1:numel(valores)
    re = real(valores(k));
    im = imag(valores(k));
    if abs(re) <= cero, re = 0; end
    if abs(im) <= cero, im = 0; end
    partes{k} = sprintf('%.6g', re + 0);
    if im ~= 0, partes{k} = [partes{k} sprintf('%+.6gj', im)]; end
  end
  texto = strjoin(partes, ', ');
end
