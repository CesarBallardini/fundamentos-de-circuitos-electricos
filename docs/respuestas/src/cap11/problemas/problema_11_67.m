function problema_11_67()
  % Problema 11.67 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia de la fuente y de la carga de un inversor.
  % Tierra virtual: I = Vs/(8 + j6), Vo = −I (10 || −j5); S = Vs I*, P = |Vo|²/12.
  omega = 2;                                     % rad/s
  Vs = 0.6 / sqrt(2) * exp(1i * deg2rad(20 - 90));   % V rms
  Zi = 8 + 1i * omega * 3;
  Zc = 1 / (1i * omega * 0.1);
  Zf = 10 * Zc / (10 + Zc);
  I = Vs / Zi;
  Vo = -I * Zf;
  printf('a) S fuente = %.6g%+.6gj VA\n', real(Vs * conj(I)), imag(Vs * conj(I)));
  printf('b) P 12 Ω = %.6g W\n', abs(Vo)^2 / 12);
end
