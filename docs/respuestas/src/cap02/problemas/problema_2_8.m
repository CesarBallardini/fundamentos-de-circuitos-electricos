function problema_2_8()
  % Problema 2.8 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK en cuatro nodos.
  % LCK en los nodos A, Q y N de la figura 2.72, con las corrientes en mA.
  i1 = 8 - 12;   % nodo A: entra 8, salen 12 e i1
  i3 = 9 - 12;   % nodo Q: entran 12 e i3, sale 9
  i2 = i3 - i1;  % nodo N: entran i1 e i2, sale i3
  printf('i1 = %.6g mA\n', i1);
  printf('i2 = %.6g mA\n', i2);
  printf('i3 = %.6g mA\n', i3);
end
