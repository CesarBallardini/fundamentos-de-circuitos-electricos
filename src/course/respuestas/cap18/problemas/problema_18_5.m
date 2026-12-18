function problema_18_5()
  % Problema 18.5 (Alexander y Sadiku, 3.ª ed., secciones 18.2 y 18.3): diente de sierra impar.
  % Rampa de 0 a 1 entre −1 y 0, salto a −1 en el origen y rampa de −1 a 0 entre 0 y 1.
  % Planteo: Señal impar: H = −2j ∫ (t − 1) sen ωt dt entre 0 y 1.
  % La respuesta es una expresión; el programa la escribe como texto.
  printf('H(ω) = %s\n', '$\dfrac{2j(\omega - \operatorname{sen}\omega)}{\omega^{2}}$');
end
