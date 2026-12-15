function problema_3_81()
  % Problema 3.81 (Alexander y Sadiku, 3.ª ed., sección 3.8): el ejemplo 3.4 en ngspice.
  % Supernodos 1–2 y 3–4 con v1 − v2 = 20 y v3 − v4 = 3(v1 − v4) (figura 3.12).
  A = [1/2 + 1/3, 1/6,  -1/6,      -1/3;      % supernodo 1–2: entran 10 A
       -1/3,      -1/6, 1/6 + 1/4, 1 + 1/3;   % supernodo 3–4
       1,         -1,   0,         0;         % fuente de 20 V: v1 − v2 = 20
       -3,        0,    1,         2];        % fuente controlada: v3 − v4 = 3(v1 − v4)
  b = [10; 0; 20; 0];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3); v4 = x(4);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
  printf('v4 = %.6g V\n', v4);
end
