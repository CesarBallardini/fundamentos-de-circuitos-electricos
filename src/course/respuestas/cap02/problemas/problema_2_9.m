function problema_2_9()
  % Problema 2.9 (Alexander y Sadiku, 3.ª ed., sección 2.4): LCK en seis nodos.
  % LCK en los nodos A, B y TR de la figura 2.73.
  i1 = 2 + 12;    % nodo A: entra i1, salen 2 y 12
  i2 = 12 - 14;   % nodo B: entra 12, salen i2 y 14
  i3 = 8 - i2;    % nodo TR: entran i2 e i3, sale 8
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
end
