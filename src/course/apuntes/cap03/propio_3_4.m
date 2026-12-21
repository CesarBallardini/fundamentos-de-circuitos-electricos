function propio_3_4()
  % Ejemplo propio 3.4 (apuntes del capítulo 3, sección 3.5): tres lazos con un superlazo.
  % Restricción de la fuente de 2 A, LTK en el superlazo y en el lazo 3; tensiones de nodo desde las corrientes.
  % Resultado de los apuntes: i1 = 2 A, i2 = 4 A, i3 = 1.333 A; vb = 32 V, vc = 16 V, vd = 10.67 V.
  A = [-1, 1,  0;    % fuente de 2 A: i2 − i1 = 2
       2,  10, -6;   % superlazo: −36 + 2i1 + 4i2 + 6(i2 − i3) = 0
       0,  -6, 18];  % lazo 3: 6(i3 − i2) + 4i3 + 8i3 = 0
  b = [2; 36; 0];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('vb = %.6g V\n', 36 - 2 * i1);
  printf('vc = %.6g V\n', 6 * (i2 - i3));
  printf('vd = %.6g V\n', 8 * i3);
end
