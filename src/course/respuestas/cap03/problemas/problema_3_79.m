function problema_3_79()
  % Problema 3.79 (Alexander y Sadiku, 3.ª ed., sección 3.8): el circuito del 3.28 en ngspice.
  % LCK en a, b, c y d; cada fuente en serie con su resistor (figura 3.77).
  A = [1/16 + 1/4 + 1/8, -1/8,            0,                -1/4;                 % nodo a
       -1/8,             1/4 + 1/8 + 1/8, -1/4,             0;                    % nodo b
       0,                -1/4,            1/10 + 1/5 + 1/4, -1/10;                % nodo c
       -1/4,             0,               -1/10,            1/10 + 1/20 + 1/4];   % nodo d
  b = [30/4 - 45/8; 45/8; 0; -30/4];
  x = A \ b;
  va = x(1); vb = x(2); vc = x(3); vd = x(4);
  printf('va = %.6g V\n', va);
  printf('vb = %.6g V\n', vb);
  printf('vc = %.6g V\n', vc);
  printf('vd = %.6g V\n', vd);
end
