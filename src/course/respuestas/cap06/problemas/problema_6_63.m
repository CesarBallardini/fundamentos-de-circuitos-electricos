function problema_6_63()
  % Problema 6.63 (Alexander y Sadiku, 3.ª ed., sección 6.5): un inductor alimentado por dos fuentes de corriente.
  % Figura 6.85: vo = L d(i1 + i2)/dt por tramos; los saltos de i2 dan impulsos de L Di.
  L = 2;                                    % H
  t = [0 2 3 4 6];                          % s
  i1 = interp1([0 3 6], [0 3 0], t);        % A, triángulo continuo
  i2_inicio = [0 0 0 4];                    % A al empezar cada tramo
  i2_fin = [4 0 0 0];                       % A al terminar cada tramo
  v = L * (diff(i1) + i2_fin - i2_inicio) ./ diff(t);   % V en cada tramo
  saltos = i2_inicio(2:end) - i2_fin(1:end - 1);          % A en t = 2, 3 y 4 s
  partes = {};
  for k = find(saltos)
    partes{end + 1} = strrep(sprintf('%+.4g en t = %s s', L * saltos(k), numero(t(k + 1))), '-', '−');
  end
  impulsos = strjoin(partes, '; ');
  printf('vo(t) = %s V\n', tramos(t, v, 's', 1));
  printf('impulsos = %s V·s\n', impulsos);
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
