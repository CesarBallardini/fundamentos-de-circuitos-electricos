function problema_1_13()
  % Problema 1.13 (Alexander y Sadiku, 3.ª ed., secciones 1.4 y 1.5): potencia y energía con carga y tensión senoidales.
  % i = dq/dt, p = v i = 0.2π sen 8πt W, W = ∫ p dt entre 0 y 0.6 s en forma cerrada.
  t = 0.3;                              % s
  v = 10 * sin(4*pi*t);                 % V
  i = 40e-3 * pi * cos(4*pi*t);         % A, dq/dt
  W = 0.2*pi / (8*pi) * (1 - cos(8*pi*0.6));   % J, integral de 0.2π sen 8πt entre 0 y 0.6 s
  printf('a) p(0.3 s) = %.6g W\n', v * i);
  printf('b) W = %.6g mJ\n', W * 1e3);
end
