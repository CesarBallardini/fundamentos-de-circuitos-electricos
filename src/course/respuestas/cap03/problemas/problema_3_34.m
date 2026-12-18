function problema_3_34()
  % Problema 3.34 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): otros dos circuitos con cruces.
  % Redibujos sin cruces, dados por sus caras; se comprueban con la fórmula de Euler (figura 3.83).
  ramas_a = {'1 Ω', 'A', 'E'; '10 V', 'E', 'C'; '2 Ω', 'A', 'B'; '3 Ω', 'B', 'D'; '4 Ω', 'C', 'D';
             '7 Ω', 'E', 'B'; '5 Ω', 'B', 'C'; '6 Ω', 'A', 'D'};
  caras_a = {{'1 Ω', '7 Ω', '2 Ω'}, {'10 V', '5 Ω', '7 Ω'}, {'4 Ω', '3 Ω', '5 Ω'}, {'6 Ω', '2 Ω', '3 Ω'}, ...
             {'1 Ω', '10 V', '4 Ω', '6 Ω'}};
  ramas_b = {'8 Ω', 'A', 'B'; '5 Ω', 'A', 'M'; '4 Ω', 'M', 'B'; '7 Ω', 'M', 'C'; '6 Ω', 'A', 'D';
             '1 Ω', 'A', 'C'; '2 Ω', 'C', 'D'; '3 Ω', 'B', 'D'; '4 A', 'C', 'B'};
  caras_b = {{'8 Ω', '4 Ω', '5 Ω'}, {'4 A', '7 Ω', '4 Ω'}, {'1 Ω', '5 Ω', '7 Ω'}, {'8 Ω', '3 Ω', '6 Ω'}, ...
             {'4 A', '2 Ω', '3 Ω'}, {'1 Ω', '6 Ω', '2 Ω'}};
  dibujo_plano('a', ramas_a, caras_a);
  dibujo_plano('b', ramas_b, caras_b);
end

function dibujo_plano(inciso, ramas, caras)
  % Imprime si el redibujo es plano (fórmula de Euler), sus lazos y su contorno exterior.
  % ramas: {elemento, nodo, nodo} por fila; caras: celdas con los elementos de cada cara (la última, la exterior).
  extremos = ramas(:, 2:3);
  nodos = numel(unique(extremos(:)));
  n_ramas = size(ramas, 1);
  if nodos - n_ramas + numel(caras) == 2
    plano = 'sí';
  else
    plano = 'no';
  end
  printf('%s) plano = %s\n', inciso, plano);
  printf('%s) lazos = %d\n', inciso, n_ramas - nodos + 1);
  printf('%s) lazos del redibujo = %s\n', inciso, texto_caras(caras(1:end - 1)));
  printf('%s) contorno exterior = %s\n', inciso, texto_caras(caras(end)));
end

function t = texto_caras(caras)
  % «{1 Ω, 5 Ω, 3 Ω}, {…}»: cada cara con los elementos de su contorno.
  partes = cell(1, numel(caras));
  for k = 1:numel(caras)
    partes{k} = ['{' strjoin(caras{k}, ', ') '}'];
  end
  t = strjoin(partes, ', ');
end
