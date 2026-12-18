function problema_6_10()
  % Problema 6.10 (Alexander y Sadiku, 3.ª ed., sección 6.2): corriente de un capacitor con pulsos de microsegundos.
  % Figura 6.47 sobre 2 mF: i = C por la pendiente de cada tramo, en kA.
  t = [0 1e-6 3e-6 4e-6];                  % s
  v = [0 16 16 0];                         % V
  i = 2e-3 * diff(v) ./ diff(t) / 1e3;     % kA en cada tramo
  printf('i(t) = %s kA\n', tramos(t, i, 'µs', 1e6));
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
