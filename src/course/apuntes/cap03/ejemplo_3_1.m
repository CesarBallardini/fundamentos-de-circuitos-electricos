function ejemplo_3_1()
  % Ejemplo 3.1 (Alexander y Sadiku, 3.ª ed., sección 3.2, pp. 84–85): análisis nodal con dos fuentes de corriente.
  % Planteo por inspección, G v = i, y corrientes de rama por la ley de Ohm (figura 3.3).
  % Respuesta del libro: v1 = 13.33 V, v2 = 20 V, i2 = −1.6667 A, i3 = 6.666 A, i5 = 3.333 A.
  A = [1/2 + 1/4, -1/4;         % nodo 1: v1/2 + (v1 − v2)/4 = 5
       -1/4,      1/4 + 1/6];   % nodo 2: (v2 − v1)/4 + v2/6 = 10 − 5
  b = [5; 5];
  x = A \ b;
  v1 = x(1); v2 = x(2);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('i2 = %.6g A\n', (v1 - v2)/4);
  printf('i3 = %.6g A\n', v1/2);
  printf('i5 = %.6g A\n', v2/6);
end
