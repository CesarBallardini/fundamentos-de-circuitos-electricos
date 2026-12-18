function problema_11_61()
  % Problema 11.61 (Alexander y Sadiku, 3.ª ed., sección 11.7): corriente de una fuente con tres cargas.
  % S = suma de las tres cargas; Io = (S/V)* con fasor eficaz, (2S/V)* con fasor de pico.
  S = complex(1200, -800) + 2000 * exp(-1i * acos(0.707)) + complex(4000, 4000 * tan(acos(0.9)));
  V = 100i;   % 100∠90° V
  printf('Io rms = %.6g%+.6gj A\n', real(conj(S / V)), imag(conj(S / V)));
  printf('con fasor de pico: Io = %.6g%+.6gj A\n', real(conj(2 * S / V)), imag(conj(2 * S / V)));
  printf('S total = %.6g%+.6gj VA\n', real(S), imag(S));
end
