function problema_11_79()
  % Problema 11.79 (Alexander y Sadiku, 3.ª ed., sección 11.9): wattímetro ante una red con fuente controlada.
  % Nodal en c y d con io = (Vc − Vd)/20 y 2io saliendo de c; P = Re(Vc Ibc*).
  omega = 100;                                            % rad/s
  Vs = 10 / sqrt(2);                                      % V rms
  ZL = 1i * omega * 10e-3; ZC = 1 / (1i * omega * 500e-6);   % Ω: j1 y -j20
  Y = [1 / 40 + 3 / 20 + 1 / ZL, -3 / 20 - 1 / ZL;
       -1 / 20 - 1 / ZL,           1 / 20 + 1 / ZL + 1 / ZC];
  v = Y \ [Vs / 40; 0];
  Vc = v(1);
  Ibc = (Vs - Vc) / 40;
  printf('P wattímetro = %.6g W\n', real(Vc * conj(Ibc)));
end
