function problema_15_26()
  % Problema 15.26 (Alexander y Sadiku, 3.ª ed., secciones 15.2 y 15.3): valores inicial y final con polos a la derecha.
  % Valores inicial y final; los polos con parte real positiva impiden el teorema del valor final.
  funciones = {'a', [1 0 3], [1 4 0 6]; 'b', [1 -2 1], conv([1 -2], [1 2 4])};
  for k = 1:size(funciones, 1)
    [inciso, num, den] = funciones{k, :};
    printf('%s) f(0+) = %s\n', inciso, numeros(valor_inicial(num, den)));
    printf('%s) f(∞) = %s\n', inciso, valor_final(num, den));
    printf('%s) polos = %s\n', inciso, polos_texto(den));
  end
  for k = 1:size(funciones, 1)
    [inciso, num, den] = funciones{k, :};
    for s = [1e6 1e-6]
      printf('%s) s·F(s) en %g = %s\n', inciso, s, numeros(s * polyval(num, s) / polyval(den, s)));
    end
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
