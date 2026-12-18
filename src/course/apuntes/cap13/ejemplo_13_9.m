function ejemplo_13_9()
  % Ejemplo 13.9 (Alexander y Sadiku, 3.ª ed., sección 13.5, p. 579): un transformador ideal que no se puede reflejar.
  % Incógnitas [I1; I2; V1; V2]: las dos LTK y las relaciones del transformador ideal.
  % Respuesta del libro: I2 = -0.7272 A y P = 5.3 W en el resistor de 10 ohm.
  %    I1   I2   V1   V2
  A = [50  -30   1    0;     % LTK lazo 1: 20 I1 + V1 + 30 (I1 - I2) = 120
      -30   40   0   -1;     % LTK lazo 2: -V2 + 10 I2 + 30 (I2 - I1) = 0
       0    0    0.5  1;     % V2 = -V1/2
       2    1    0    0];    % I2 = -2 I1
  x = A \ [120; 0; 0; 0];
  printf('I2 = %.6g A\n', x(2));
  printf('P 10 Ω = %.6g W\n', x(2)^2 * 10);
end
