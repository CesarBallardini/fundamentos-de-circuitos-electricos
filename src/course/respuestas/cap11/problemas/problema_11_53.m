function problema_11_53()
  % Problema 11.53 (Alexander y Sadiku, 3.ª ed., sección 11.6): tres cargas en una alimentación.
  % S = SA + SB + SC; I = (S/V)* con fasor eficaz, (2S/V)* con fasor de pico.
  SA = 4000 * exp(-1i * acos(0.8));   % adelantado: Q < 0
  SB = 2400 * exp(1i * acos(0.6));
  SC = complex(1000, 500);
  S = SA + SB + SC;
  V = 120 * exp(1i * deg2rad(30));
  if imag(S) < 0
    tipo = 'adelantado';
  else
    tipo = 'atrasado';
  end
  printf('S total = %.6g%+.6gj VA\n', real(S), imag(S));
  printf('a) I rms = %.6g%+.6gj A\n', real(conj(S / V)), imag(conj(S / V)));
  printf('con fasor de pico: a) I = %.6g%+.6gj A\n', real(conj(2 * S / V)), imag(conj(2 * S / V)));
  printf('b) fp = %.6g\n', real(S) / abs(S));
  printf('fp es = %s\n', tipo);
end
