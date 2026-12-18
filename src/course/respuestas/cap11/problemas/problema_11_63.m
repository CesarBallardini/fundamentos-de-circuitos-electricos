function problema_11_63()
  % Problema 11.63 (Alexander y Sadiku, 3.ª ed., sección 11.7): corriente de una fuente con tres cargas.
  % S = Σ Sk (la tercera, P = Q/tan θ); Io = (S/V)* eficaz o (2S/V)* de pico.
  S = complex(12e3, -12e3 * tan(acos(0.866))) + complex(16e3, 16e3 * tan(acos(0.85))) ...
      + complex(20e3 / tan(acos(0.6)), 20e3);
  printf('Io rms = %.6g%+.6gj A\n', real(conj(S / 220)), imag(conj(S / 220)));
  printf('con fasor de pico: Io = %.6g%+.6gj A\n', real(conj(2 * S / 220)), imag(conj(2 * S / 220)));
end
