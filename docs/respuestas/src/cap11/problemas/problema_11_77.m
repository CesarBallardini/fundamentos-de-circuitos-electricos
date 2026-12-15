function problema_11_77()
  % Problema 11.77 (Alexander y Sadiku, 3.ª ed., sección 11.9): lectura de un wattímetro.
  % I = Vs/(6 + j8 + Zp), Zp = 15 || −j5; P = Re(Vc I*).
  omega = 2;                            % rad/s
  Vs = 120 / sqrt(2);                   % V rms
  Zc = 1 / (1i * omega * 0.1);
  Zp = 15 * Zc / (15 + Zc);
  I = Vs / (6 + 1i * omega * 4 + Zp);
  Vc = I * Zp;
  printf('P wattímetro = %.6g W\n', real(Vc * conj(I)));
end
