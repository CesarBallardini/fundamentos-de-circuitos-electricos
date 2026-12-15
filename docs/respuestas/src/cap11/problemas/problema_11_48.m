function problema_11_48()
  % Problema 11.48 (Alexander y Sadiku, 3.ª ed., sección 11.6): potencia compleja de cargas dadas por dos datos.
  % S = P + jQ; b) P = |Q|/tan θ; c) P = √(S² − Q²); d) |S| = V²/|Z|, Q = √(S² − P²).
  Sa = complex(269, -150);
  Sb = complex(2000 / tan(acos(0.9)), -2000);
  Sc = complex(sqrt(600^2 - 450^2), 450);
  S_d = 220^2 / 40;
  Sd = complex(1000, sqrt(S_d^2 - 1000^2));
  printf('a) S = %.6g%+.6gj VA\n', real(Sa), imag(Sa));
  printf('b) S = %.6g%+.6gj VA\n', real(Sb), imag(Sb));
  printf('c) S = %.6g%+.6gj VA\n', real(Sc), imag(Sc));
  printf('d) S = %.6g%+.6gj VA\n', real(Sd), imag(Sd));
end
