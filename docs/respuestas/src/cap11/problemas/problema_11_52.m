function problema_11_52()
  % Problema 11.52 (Alexander y Sadiku, 3.ª ed., sección 11.6): tres cargas en una alimentación.
  % S = SA + SB + SC; fp = P/|S|; I = (S/V)*.
  SA = complex(2000, 2000 * tan(acos(0.8)));
  SB = 3000 * exp(-1i * acos(0.4));   % adelantado: Q < 0
  SC = complex(1000, 500);
  S = SA + SB + SC;
  V = 120 * exp(1i * deg2rad(45));
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('S total = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('a) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
  printf('b) I rms = %.6g%+.6gj A\n', real(conj(S / V)), imag(conj(S / V)));
end
