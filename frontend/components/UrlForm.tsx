const UrlForm = () => {
  return (
    <section className="w-full max-w-2xl rounded-2xl border border-blue-100 bg-white p-6 text-gray-900 shadow-xl shadow-blue-900/10 sm:p-10">
      <div className="mb-6 text-center">
        <h1 className="text-3xl font-bold tracking-tight sm:text-4xl">
          Shorten your <span className="text-blue-600">link</span>
        </h1>
        <p className="mt-2 text-sm text-gray-600 sm:text-base">
          Paste a long URL and get a short one that&apos;s easy to share.
        </p>
      </div>

      <form className="flex flex-col gap-3 sm:flex-row">
        <label htmlFor="original-url" className="sr-only">
          Long URL
        </label>
        <input
          id="original-url"
          name="originalUrl"
          type="url"
          required
          maxLength={2048}
          placeholder="https://example.com/a/very/long/link"
          className="w-full min-w-0 flex-1 rounded-lg border border-blue-200 bg-blue-50/50 px-4 py-3 outline-none transition placeholder:text-gray-400 focus:border-blue-500 focus:bg-white focus:ring-4 focus:ring-blue-100"
        />
        <button
          type="submit"
          className="cursor-pointer rounded-lg bg-gray-900 px-6 py-3 font-semibold whitespace-nowrap text-white shadow-md transition hover:brightness-110 focus-visible:ring-4 focus-visible:ring-blue-200 focus-visible:outline-none"
        >
          Submit
        </button>
      </form>
    </section>
  );
};

export default UrlForm;
