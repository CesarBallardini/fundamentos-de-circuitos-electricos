function ejemplo_3_9()
  % Ejemplo 3.9 (Alexander y Sadiku, 3.ª ed., sección 3.6, pp. 103–104): la matriz de resistencias por inspección.
  % Matriz de resistencias por inspección (figura 3.29); el libro sólo plantea el sistema.
  % Respuesta del libro: sólo el sistema; resolviéndolo, i1 = 0.3829 A, i2 = 0.2110 A, i3 = −0.4878 A,
  % i4 = −0.7184 A, i5 = −1.986 A.
  A = [5 + 2 + 2, -2,                -2,        0,         0;        % lazo 1
       -2,        2 + 4 + 1 + 1 + 2, -4,        -1,        -1;       % lazo 2
       -2,        -4,                2 + 3 + 4, 0,         0;        % lazo 3
       0,         -1,                0,         1 + 3 + 4, -3;       % lazo 4
       0,         -1,                0,         -3,        3 + 1];   % lazo 5
  b = [4; 10 - 4; 6 - 12; 0; -6];
  x = A \ b;
  i1 = x(1); i2 = x(2); i3 = x(3); i4 = x(4); i5 = x(5);
  printf('i1 = %.6g A\n', i1);
  printf('i2 = %.6g A\n', i2);
  printf('i3 = %.6g A\n', i3);
  printf('i4 = %.6g A\n', i4);
  printf('i5 = %.6g A\n', i5);
end
