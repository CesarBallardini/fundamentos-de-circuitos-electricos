function problema_4_1()
  % Problema 4.1 (Alexander y Sadiku, 3.ª ed., sección 4.2): escalera alimentada con 1 V y con 10 V.
  % Con 1 V: Req = 1 + 8 || 8 = 5 ohm y divisor de corriente; con 10 V, por linealidad, diez veces más.
  req = 1 + 8 * 8 / (8 + 8);   % 8 ohm en paralelo con 5 + 3 ohm
  i = 1 / req;                 % corriente de la fuente con vs = 1 V
  io = i * 8 / (8 + 8);        % divisor de corriente
  printf('io con 1 V = %.6g A\n', io);
  printf('io con 10 V = %.6g A\n', 10 * io);
end
