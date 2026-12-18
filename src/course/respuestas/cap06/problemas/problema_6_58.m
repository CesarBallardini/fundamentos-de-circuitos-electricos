function problema_6_58()
  % Problema 6.58 (Alexander y Sadiku, 3.ª ed., sección 6.5): tensión de un inductor con corriente triangular.
  % Figura 6.80 sobre 3 H: v = L di/dt con la pendiente de cada tramo.
  t = [0 1 2 3 4 5 6];              % s
  i = [0 2 0 2 0 2 0];              % A
  v = 3 * diff(i) ./ diff(t);       % V en cada tramo
  printf('v(t) = %s V\n', tramos(t, v, 's', 1));
end

function s = numero(x)
  % Texto de un número con hasta 4 cifras significativas y el signo menos tipográfico.
  s = strrep(sprintf('%.4g', x), '-', '−');
end

function s = tramos(limites, valores, unidad, escala)
  % Texto de una función constante por tramos: «20 en 0 < t < 2 ms; −20 en 2 < t < 6 ms».
  partes = cell(1, numel(valores));
  for k = 1:numel(valores)
    partes{k} = sprintf('%s en %s < t < %s %s', numero(valores(k)), numero(limites(k) * escala), ...
                        numero(limites(k + 1) * escala), unidad);
  end
  s = strjoin(partes, '; ');
end
