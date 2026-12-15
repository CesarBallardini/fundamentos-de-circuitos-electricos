function problema_11_78()
  % Problema 11.78 (Alexander y Sadiku, 3.ª ed., sección 11.9): lectura de un wattímetro.
  % Z = 5 + j4 + (4 || −j3); I = Vs/(10 + Z); P = Re(Vc I*).
  omega = 4;                              % rad/s
  Vs = 20 / sqrt(2);                      % V rms
  Zc = 1 / (1i * omega / 12);
  Z = 5 + 1i * omega * 1 + 4 * Zc / (4 + Zc);
  I = Vs / (10 + Z);
  Vc = I * Z;
  printf('P wattímetro = %.6g W\n', real(Vc * conj(I)));
end
