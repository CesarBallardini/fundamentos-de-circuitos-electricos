function problema_1_32()
  % Problema 1.32 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): tiempo que tardan 15 C con 20 μA.
  % t = q/I, en segundos, horas y días.
  t = 15 / 20e-6;   % s
  printf('t = %.6g s\n', t);
  printf('t = %.6g h\n', t / 3600);
  printf('t = %.6g días\n', t / (24 * 3600));
end
