function ejemplo_2_5()
  % Ejemplo 2.5 (Alexander y Sadiku, 3.ª ed., sección 2.4, p. 40): LTK en un lazo (figura 2.21).
  % Incógnitas [i; v1; v2]: LTK -20 + v1 - v2 = 0, y Ohm v1 = 2 i, v2 = -3 i.
  % Respuesta del libro: i = 4 A, v1 = 8 V, v2 = -12 V.
  A = [ 0  1 -1;    % LTK: v1 - v2 = 20
       -2  1  0;    % Ohm: v1 = 2 i
        3  0  1];   % Ohm: v2 = -3 i (i entra a 3 Ω por su -)
  b = [20; 0; 0];
  x = A \ b;
  printf('i = %.6g A\n', x(1));
  printf('v1 = %.6g V\n', x(2));
  printf('v2 = %.6g V\n', x(3));
end
