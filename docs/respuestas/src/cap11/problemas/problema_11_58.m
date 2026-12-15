function problema_11_58()
  % Problema 11.58 (Alexander y Sadiku, 3.ª ed., sección 11.7): potencia compleja del resistor de 10 kΩ.
  % Io = 0.2/500; Vc = −20Io/(1/4k + 1/(10k − j2k)); S = |I|²·10 kΩ.
  Io = 0.2 / 500;                      % A rms
  Z_rama = -3e3i + 1e3i + 10e3;        % -j3 kΩ, j1 kΩ y 10 kΩ en serie
  Vc = -20 * Io / (1 / 4e3 + 1 / Z_rama);   % la fuente 20Io sale del nodo c
  I10k = Vc / Z_rama;
  printf('S 10 kΩ = %.6g%+.6gj VA\n', real(complex(abs(I10k)^2 * 10e3)), imag(complex(abs(I10k)^2 * 10e3)));
end
