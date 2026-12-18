function problema_11_64()
  % Problema 11.64 (Alexander y Sadiku, 3.ª ed., sección 11.7): corriente de una fuente en paralelo con otra.
  % S de Is = Scarga − SVs; Is = (S/V)*.
  V = 120;                       % V rms
  S_carga = V^2 / conj(8 + 12i);
  S_fuente_v = complex(2500, -400);
  printf('Is rms = %.6g%+.6gj A\n', real(conj((S_carga - S_fuente_v) / V)), imag(conj((S_carga - S_fuente_v) / V)));
end
