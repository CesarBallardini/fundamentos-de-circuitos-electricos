function problema_10_20()
  % Problema 10.20 (Alexander y Sadiku, 3.ª ed., sección 10.2): amplitud y fase de un divisor RLC.
  % Las respuestas son expresiones: se escriben como texto.

  printf('Vo/Vs = %s\n', '$\dfrac{j\omega L}{R(1-\omega^2LC)+j\omega L}$');
  printf('A = %s\n', '$\dfrac{V_m\,\omega L}{\sqrt{R^2(1-\omega^2LC)^2+\omega^2L^2}}$');
  printf('φ = %s\n', '$90^\circ-\tan^{-1}\dfrac{\omega L}{R(1-\omega^2LC)}$');
end
