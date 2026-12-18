function problema_3_22()
  % Problema 3.22 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): una fuente controlada en una rama a tierra.
  % LCK en v1 y v2 con vY = −5vo y vo = 12 − v1 (figura 3.71).
  A = [1/2 + 1/4 + 1/8, -1/8;       % nodo v1
       -1/8 - 5,        1/8 + 1];   % nodo v2
  b = [12/2 - 3; 3 - 5*12];
  x = A \ b;
  v1 = x(1); v2 = x(2);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
end
