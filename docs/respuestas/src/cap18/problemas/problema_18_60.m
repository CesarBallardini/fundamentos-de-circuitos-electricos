function problema_18_60()
  % Problema 18.60 (Alexander y Sadiku, 3.ª ed., sección 18.7): respuesta a una suma de senoides.
  % Fuente is = 10 + 8 cos(2πt + 30°) + 5 cos(4πt − 150°) mA sobre 1 F ∥ (2 Ω en serie con 1 H); v del inductor.
  % Planteo: Divisor de corriente: IL = Is/(1 + jω)² y V = jωIL; cada armónica con su ω (fasores de pico); la cd da
  % V = 0 porque el inductor es un cortocircuito.
  w = [2 * pi, 4 * pi];                                   % rad/s
  Is = [8 * exp(1i * 30 * pi / 180), 5 * exp(-1i * 150 * pi / 180)];   % mA, fasores de pico
  V = 1i * w .* Is ./ (1 + 1i * w).^2;                    % V = jω·IL, IL = Is/(1 + jω)²
  v1 = V(1); v2 = V(2);
  texto = ['$', sprintf('%.4g', abs(v1)), '\cos(2\pi t - ', sprintf('%.2f', -angle(v1) * 180 / pi), '^\circ)', ...
           ' + ', sprintf('%.4g', abs(v2)), '\cos(4\pi t + ', sprintf('%.2f', angle(v2) * 180 / pi), '^\circ)$'];
  printf('V(2π) = %.6g%+.6gi mV\n', real(v1), imag(v1));
  printf('V(4π) = %.6g%+.6gi mV\n', real(v2), imag(v2));
  printf('v(t) = %s mV\n', texto);
end
