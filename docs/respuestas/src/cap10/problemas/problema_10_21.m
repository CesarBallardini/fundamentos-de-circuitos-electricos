function problema_10_21()
  % Problema 10.21 (Alexander y Sadiku, 3.ª ed., sección 10.2): un pasabajos y un pasaaltos LC.
  % Las respuestas son expresiones (texto) y los valores límite.

  printf('a) Vo/Vi = %s\n', '$\dfrac{1}{1-\omega^2LC+j\omega RC}$');
  printf('a) ω = 0 = %.6g\n', 1);
  printf('a) ω → ∞ = %.6g\n', 0);
  printf('a) ω² = 1/LC = %s\n', '$-\dfrac{j}{R}\sqrt{L/C}$');
  printf('b) Vo/Vi = %s\n', '$\dfrac{-\omega^2LC}{1-\omega^2LC+j\omega RC}$');
  printf('b) ω = 0 = %.6g\n', 0);
  printf('b) ω → ∞ = %.6g\n', 1);
  printf('b) ω² = 1/LC = %s\n', '$\dfrac{j}{R}\sqrt{L/C}$');
end
