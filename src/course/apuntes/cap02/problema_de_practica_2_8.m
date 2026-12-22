function problema_de_practica_2_8()
  % Problema de práctica 2.8 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 43): corrientes y tensiones de dos lazos.
  % Figura 2.28: LCK en el nodo central, (5 - v2)/2 = v2/8 + (v2 + 3)/4.
  % Respuesta del libro: v1 = 3 V, v2 = 2 V, v3 = 5 V, i1 = 1.5 A, i2 = 0.25 A, i3 = 1.25 A.
  v2 = (5/2 - 3/4) / (1/2 + 1/8 + 1/4);   % V
  v1 = 5 - v2;
  v3 = v2 + 3;
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
  printf('i1 = %.6g A\n', v1 / 2);
  printf('i2 = %.6g A\n', v2 / 8);
  printf('i3 = %.6g A\n', v3 / 4);
end
