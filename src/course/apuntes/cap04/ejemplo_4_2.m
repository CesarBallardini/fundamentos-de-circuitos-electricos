function ejemplo_4_2()
  % Ejemplo 4.2 (Alexander y Sadiku, 3.ª ed., sección 4.2, p. 130): escalera resuelta hacia atrás.
  % Se supone Io = 1 A y se recorre la escalera hacia la fuente; luego Io = 15/Is.
  % Respuesta del libro: Is = 5 A para Io = 1 A; Io = 3 A con 15 A.
  io = 1;                 % valor supuesto
  v1 = (3 + 5) * io;
  i1 = v1 / 4;
  i2 = i1 + io;           % LCK en el nodo 1
  v2 = v1 + 2 * i2;
  i3 = v2 / 7;
  i4 = i2 + i3;           % LCK en el nodo 2
  printf('Is para Io = 1 A = %.6g A\n', i4);
  printf('Io = %.6g A\n', 15 / i4 * io);
end
