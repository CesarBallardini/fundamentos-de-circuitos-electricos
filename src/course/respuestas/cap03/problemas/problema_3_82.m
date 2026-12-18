function problema_3_82()
  % Problema 3.82 (Alexander y Sadiku, 3.ª ed., sección 3.8): red dada por su lista de elementos.
  % v4 = 100 V; LCK en el nodo 1 y en el supernodo 2–3 con v3 − v2 = 3(v1 − v3); F1 no aporta.
  v4 = 100;   % fuente de 100 V
  A = [1/2e3 + 1/3e3,  -1/2e3,        -1/3e3;                  % nodo 1: entran 4 A (F1 lleva 0 A)
       -1/2e3 - 1/3e3, 1/2e3 + 1/4e3, 1/3e3 + 1/8e3 + 1/6e3;   % supernodo 2–3
       -3,             -1,            4];                      % fuente controlada: v3 − v2 = 3(v1 − v3)
  b = [4; v4/6e3; 0];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('red = %s\n', 'R1 de 1 a 2, R2 de 2 a tierra, R3 de 3 a tierra, R4 de 3 a 4, R5 de 1 a 3; 100 V de 4 a tierra; 4 A que entra a 1; fuente de corriente de 1 a 3 controlada por la corriente del amperímetro de 0 V del nodo 5; fuente de tensión de 3 (+) a 2 (−) controlada por v1 − v3');
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
  printf('v4 = %.6g V\n', v4);
end
