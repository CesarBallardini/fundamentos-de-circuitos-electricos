function problema_11_71()
  % Problema 11.71 (Alexander y Sadiku, 3.ª ed., sección 11.8): tres cargas: impedancia, fp y corriente.
  % S = Σ Sk; Zeq = Vrms²/S*; fp = P/|S|; I = (S/V)*.
  V = 120;   % V rms
  S = complex(60e3 / tan(acos(0.85)), 60e3) + complex(90e3, -50e3) + complex(100e3, 0);
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('S total = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('a) Zeq = %.6g%+.6gj Ω\n', real(V^2 / conj(S)), imag(V^2 / conj(S)));
  printf('b) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('c) I rms = %.6g%+.6gj A\n', real(conj(S / V)), imag(conj(S / V)));
end
