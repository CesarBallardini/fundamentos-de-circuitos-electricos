function problema_3_33()
  % Problema 3.33 (Alexander y Sadiku, 3.ª ed., secciones 3.4 y 3.5): dos circuitos dibujados con un cruce.
  % Redibujos sin cruce, dados por sus caras; se comprueban con la fórmula de Euler (figura 3.82).
  ramas_a = {'1 Ω', 'A', 'B'; '3 Ω', 'A', 'D'; '2 Ω', 'A', 'C'; '4 Ω', 'B', 'C'; '5 Ω', 'B', 'D';
             '6 Ω', 'C', 'D'; '2 A', 'C', 'B'};
  caras_a = {{'1 Ω', '5 Ω', '3 Ω'}, {'4 Ω', '6 Ω', '5 Ω'}, {'2 Ω', '3 Ω', '6 Ω'}, {'4 Ω', '2 A'}, ...
             {'1 Ω', '2 A', '2 Ω'}};
  ramas_b = {'12 V', 'a', 'd'; '3 Ω', 'a', 'b'; '2 Ω', 'b', 'c'; '1 Ω', 'd', 'c'; '4 Ω', 'a', 'c';
             '5 Ω', 'b', 'd'};
  caras_b = {{'3 Ω', '5 Ω', '12 V'}, {'2 Ω', '1 Ω', '5 Ω'}, {'4 Ω', '12 V', '1 Ω'}, {'3 Ω', '2 Ω', '4 Ω'}};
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
