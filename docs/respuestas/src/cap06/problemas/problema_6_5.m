function problema_6_5()
  % Problema 6.5 (Alexander y Sadiku, 3.ª ed., sección 6.2): corriente de un capacitor con tensión triangular.
  % Figura 6.45 sobre 4 µF: i = C por la pendiente de cada tramo.
  t = [0 2e-3 6e-3 8e-3];                  % s
  v = [0 10 -10 0];                        % V
  i = 4e-6 * diff(v) ./ diff(t) * 1e3;     % mA en cada tramo
  printf('i(t) = %s mA\n', tramos(t, i, 'ms', 1e3));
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
