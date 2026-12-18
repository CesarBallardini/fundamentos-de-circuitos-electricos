function ejemplo_3_4()
  % Ejemplo 3.4 (Alexander y Sadiku, 3.ª ed., sección 3.3, pp. 91–92): dos supernodos y una fuente controlada.
  % LCK en los supernodos 1-2 y 3-4 y las restricciones de las dos fuentes (figura 3.12).
  % Respuesta del libro: v1 = 26.67 V, v2 = 6.667 V, v3 = 173.33 V, v4 = −46.67 V.
  A = [1/2 + 1/3, 1/6,  -1/6,      -1/3;      % supernodo 1-2: v1/2 + (v1 − v4)/3 + (v2 − v3)/6 = 10
       -1/3,      -1/6, 1/6 + 1/4, 1 + 1/3;   % supernodo 3-4: (v3 − v2)/6 + v3/4 + v4 + (v4 − v1)/3 = 0
       1,         -1,   0,         0;         % fuente de 20 V: v1 − v2 = 20
       -3,        0,    1,         -1 + 3];   % fuente controlada: v3 − v4 = 3(v1 − v4)
  b = [10; 0; 20; 0];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3); v4 = x(4);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
  printf('v4 = %.6g V\n', v4);
end
