public function up()
{
    Schema::create('deputados', function (Blueprint $table) {
        $table->id();
        $table->integer('id_api')->unique(); // ID da API da Câmara
        $table->string('nome');
        $table->string('sigla_partido')->nullable();
        $table->string('sigla_uf')->nullable();
        $table->string('uri')->nullable();
        $table->timestamps();
    });
}
