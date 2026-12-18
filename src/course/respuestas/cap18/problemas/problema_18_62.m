function problema_18_62()
  % Problema 18.62 (Alexander y Sadiku, 3.ª ed., sección 18.7): bandas laterales de una voz en AM.
  % Voz de 0.4 a 3.5 kHz modulando en AM una portadora de 10 MHz.
  % Planteo: Cada componente f de la voz aparece en fc ± f: superior de fc + 0.4 kHz a fc + 3.5 kHz e inferior de fc
  % − 3.5 kHz a fc − 0.4 kHz.
  % Las respuestas son rangos de frecuencias; el programa los escribe como texto.
  printf('lateral superior = %s kHz\n', '10 000.4 a 10 003.5');
  printf('lateral inferior = %s kHz\n', '9996.5 a 9999.6');
end
