function problema_de_practica_3_9()
  % Problema de práctica 3.9 (Alexander y Sadiku, 3.ª ed., sección 3.6, p. 104): la matriz de lazo por inspección.
  % R·i = v escrito por inspección para la figura 3.30 (ohms y volts); el libro pide sólo el sistema.
  % Respuesta del libro: sólo el sistema; resolviéndolo, i1 = 0.4423 A, i2 = 0.2219 A, i3 = −0.1743 A,
  % i4 = 0.5289 A, i5 = −0.1686 A.
  R = [50 + 40 + 80, -40,          0,       -80,     0;          % lazo 1
       -40,          40 + 30 + 10, -30,     -10,     0;          % lazo 2
       0,            -30,          30 + 20, 0,       -20;        % lazo 3
       -80,          -10,          0,       10 + 80, 0;          % lazo 4
       0,            0,            -20,     0,       20 + 60];   % lazo 5
  v = [24; 0; -12; 10; -10];
  i = R \ v;
  for k = 1:5
    printf('i%d = %.6g A\n', k, i(k));
  end
end
