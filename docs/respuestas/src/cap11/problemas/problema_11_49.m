function problema_11_49()
  % Problema 11.49 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia compleja de cuatro cargas más.
  % a) Q = P tan θ; b) Q = −√(S² − P²); c) S = Vrms Irms*; d) S = Vrms²/Z*.
  Sa = complex(4000, 4000 * tan(acos(0.86)));
  Sb = complex(1600, -sqrt(2000^2 - 1600^2));
  Sc = 208 * exp(1i * deg2rad(20)) * conj(6.5 * exp(-1i * deg2rad(50)));
  Sd = 120^2 / conj(40 + 60i);
  printf('a) S = %.6g%+.6gj VA\n', real(Sa), imag(Sa));
  printf('b) S = %.6g%+.6gj VA\n', real(Sb), imag(Sb));
  printf('c) S = %.6g%+.6gj VA\n', real(Sc), imag(Sc));
  printf('d) S = %.6g%+.6gj VA\n', real(Sd), imag(Sd));
end
