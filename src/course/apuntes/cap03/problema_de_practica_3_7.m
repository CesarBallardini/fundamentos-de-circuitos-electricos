function problema_de_practica_3_7()
  % Problema de práctica 3.7 (Alexander y Sadiku, 3.ª ed., sección 3.5, p. 100): un superlazo y un lazo más.
  % Restricción de la fuente de 3 A, LTK en el superlazo y en el lazo 3 de la figura 3.25 (corrientes horarias).
  % Respuesta del libro: i1 = 3.474 A, i2 = 0.4737 A, i3 = 1.1052 A.
  A = [1,  -1, 0;     % fuente de 3 A: i1 − i2 = 3
       2,  12, -6;    % superlazo: −6 + 2(i1 − i3) + 4(i2 − i3) + 8i2 = 0
       -2, -4, 8];    % lazo 3: 2(i3 − i1) + 2i3 + 4(i3 − i2) = 0
  b = [3; 6; 0];
  x = A \ b;
  printf('i1 = %.6g A\n', x(1));
  printf('i2 = %.6g A\n', x(2));
  printf('i3 = %.6g A\n', x(3));
end
