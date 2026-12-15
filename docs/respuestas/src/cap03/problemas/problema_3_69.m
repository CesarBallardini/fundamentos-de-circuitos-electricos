function problema_3_69()
  % Problema 3.69 (Alexander y Sadiku, 3.ª ed., sección 3.6): nodal por inspección en kΩ y mA.
  % G por inspección (mS) y corrientes de fuente que entran a cada nodo (mA) (figura 3.113).
  A = [1/2 + 1/4 + 1, -1/4,            -1;         % nodo v1
       -1/4,          1/4 + 1/2 + 1/4, -1/4;       % nodo v2
       -1,            -1/4,            1 + 1/4];   % nodo v3
  b = [20; 5; 10 - 5];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('ecuaciones = %s\n', '1.75v1 − 0.25v2 − v3 = 20, −0.25v1 + v2 − 0.25v3 = 5, −v1 − 0.25v2 + 1.25v3 = 5 (conductancias en mS, corrientes en mA)');
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
