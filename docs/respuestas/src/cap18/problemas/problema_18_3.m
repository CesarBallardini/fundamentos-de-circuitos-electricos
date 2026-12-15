function problema_18_3()
  % Problema 18.3 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): rampa impar entre −2 y 2.
  % Rampa f = t/2 entre −2 y 2 (de −1 a 1), nula fuera.
  % Planteo: Señal impar: F = −2j ∫ (t/2) sen ωt dt entre 0 y 2, por partes.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('F(ω) = %s\n', '$\dfrac{j(2\omega\cos 2\omega - \operatorname{sen} 2\omega)}{\omega^{2}}$');
end
