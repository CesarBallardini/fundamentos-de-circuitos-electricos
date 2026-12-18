function problema_11_86()
  % Problema 11.86 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): impedancia interna para una antena.
  % Zint = Zantena* = 75 − jωL; C = 1/(ω|X|).
  omega = 2 * pi * 4.12e6;           % rad/s
  Z_antena = 75 + 1i * omega * 4e-6;
  Zint = conj(Z_antena);
  printf('Zint = %.6g%+.6gj Ω\n', real(Zint), imag(Zint));
  printf('C equivalente = %.6g F\n', -1 / (omega * imag(Zint)));
end
