function problema_1_7()
  % Problema 1.7 (Alexander y Sadiku, 3.ª ed., sección 1.3): corriente correspondiente a una carga triangular.
  % Figura 1.24: la corriente es la pendiente de cada tramo recto de q(t).
  T = [0, 2, 6, 8];       % quiebres de q(t), s
  Q = [0, 50, -50, 0];    % carga en cada quiebre, C
  i = diff(Q) ./ diff(T); % pendiente de cada tramo, A
  partes = cell(1, numel(i));
  for k = 1:numel(i)
    partes{k} = sprintf('%g A en %g < t < %g s', i(k), T(k), T(k + 1));
  end
  tramos = strjoin(partes, ', ');
  printf('i(t) = %s\n', tramos);
end
