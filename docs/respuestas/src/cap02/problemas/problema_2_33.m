function problema_2_33()
  % Problema 2.33 (Alexander y Sadiku, 3.ª ed., secciones 2.5 y 2.6): una red de conductancias.
  % Conductancias: en paralelo se suman; en serie, G1 G2/(G1 + G2) (figura 2.97).
  G_b = 2 + 6 * 3 / (6 + 3);         % vista desde el nodo de 2 S
  G_rama = 4 * G_b / (4 + G_b);      % 4 S en serie con G_b
  v = 9 / (1 + G_rama);
  printf('v = %.6g V\n', v);
  printf('i = %.6g A\n', v * G_rama);
end
