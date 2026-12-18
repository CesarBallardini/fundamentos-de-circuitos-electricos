function problema_3_26()
  % Problema 3.26 (Alexander y Sadiku, 3.ª ed., secciones 3.2 y 3.3): tres nodos con fuentes en serie con resistores.
  % LCK en v1, v2 y v3 con io = (v1 − v3)/10 (figura 3.75).
  A = [1/10 + 1/5 + 1/20, -1/5,            -1/10;                % nodo v1
       -1/5 - 0.4/5,      1/5 + 1/5 + 1/5, -1/5 + 0.4/5;         % nodo v2: rama (v2 − 4io)/5
       -1/10,             -1/5,            1/10 + 1/5 + 1/15];   % nodo v3
  b = [15/20 - 3; 0; 3 - 10/15];
  x = A \ b;
  v1 = x(1); v2 = x(2); v3 = x(3);
  printf('v1 = %.6g V\n', v1);
  printf('v2 = %.6g V\n', v2);
  printf('v3 = %.6g V\n', v3);
end
