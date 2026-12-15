function problema_11_96()
  % Problema 11.96 (Alexander y Sadiku, 3.ª ed., problemas de mayor extensión): carga adaptada a un amplificador.
  % ZL = ZTh* (capacitor de 1/(ωX) en serie con 40 Ω); Pmáx = VTh²/(4RTh).
  ZTh = 40 + 8i; VTh = 146;   % Ω, V rms
  printf('a) ZL = %.6g%+.6gj Ω\n', real(conj(ZTh)), imag(conj(ZTh)));
  printf('a) C = %.6g F\n', 1 / (2 * pi * 300 * imag(ZTh)));
  printf('b) P = %.6g W\n', VTh^2 / (4 * real(ZTh)));
end
